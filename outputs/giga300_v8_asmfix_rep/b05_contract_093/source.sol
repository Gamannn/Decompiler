pragma solidity ^0.5.10;

library SafeMath {

    function add(uint x, uint y) internal pure returns (uint z) {
        require((z = x + y) >= x);
    }

    function sub(uint x, uint y) internal pure returns (uint z) {
        require((z = x - y) <= x);
    }

    function mul(uint x, uint y) internal pure returns (uint z) {
        require(y == 0 || (z = x * y) / y == x);
    }
}

contract MarginManager {
    uint constant MAX_CAPITAL = 1 ether;
    uint constant MIN_CAPITAL = 0.1 ether;
    uint constant MIN_LEVERAGE = 10;
    uint constant MAX_LEVERAGE = 100;
    uint constant LEVERAGE_PRECISION = 10**18;
    uint constant PRICE_PRECISION = 10**18;
    uint constant POSITION_SIZE_PRECISION = 10**18;
    uint constant RISK_REWARD_RATIO = 10;
    uint constant INSURANCE_FUND_PERCENT = 10;
    uint constant LIQUIDATION_THRESHOLD = 10;
    uint constant LIQUIDATION_BONUS = 5;
    uint constant MIN_PRICE_IMPACT = 10;
    uint constant MAX_POSITIONS_PER_ACCOUNT = 100;
    uint constant MAX_POSITIONS_TOTAL = 1000;
    uint constant MAX_OPEN_INTEREST = 100 ether;
    uint constant MAX_LIQUIDATIONS_PER_BLOCK = 10;
    uint constant MAX_LIQUIDATION_DISTANCE = 100;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ = 100*100;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT = 100;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV = 10000;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_HALF = 5000;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_QUARTER = 2500;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_EIGHTH = 1250;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_SIXTEENTH = 625;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_THIRTYSECOND = 312;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_SIXTYFOURTH = 156;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_TWELFTHEIGHTY = 78;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_TWOHUNDREDFIFTYSIXTH = 39;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_FOURHUNDREDTHIRTYTWO = 19;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_EIGHTHUNDREDSEVENTYSIX = 9;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_ONEPOINTSEVENTHMILLION = 4;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_THREEPOINTFORTYMILLION = 2;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_SEVENPOINTEIGHTMILLION = 1;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_TENPOINTNINEHUNDREDFIVEMILLION = 0;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_TWENTYEIGHTPOINTONEHUNDREDTWENTYFIVEMILLION = 0;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_FIFTYPOINTTHREEHUNDREDTHIRTYONEMILLION = 0;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_ONEHUNDREDPOINTSIXTHREEHUNDREDNINETYONEMILLION = 0;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_TWOHUNDREDPOINTNINEHUNDREDTHREESIXTYONEMILLION = 0;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_THREEHUNDREDPOINTFIVEHUNDREDNINTYTHREEONEMILLION = 0;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_FOURHUNDREDPOINTSEVENHUNDREDFORTYONEMILLION = 0;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_FIVEHUNDREDPOINTNINEHUNDREDFIFTYONEMILLION = 0;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_SIXHUNDREDPOINTELEVENHUNDREDSIXTYONEMILLION = 0;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_SEVENHUNDREDPOINTTHREEHUNDREDTWENTYONEMILLION = 0;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_EIGHTHUNDREDPOINTFIVEHUNDREDTHIRTYONEMILLION = 0;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_NINEHUNDREDPOINTSEVENHUNDREDFORTYONEMILLION = 0;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_ONEPOINTSEVENTHMILLION = 4;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_THREEPOINTFORTYMILLION = 2;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_SEVENPOINTEIGHTMILLION = 1;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_TENPOINTNINEHUNDREDFIVEMILLION = 0;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_TWENTYEIGHTPOINTONEHUNDREDTWENTYFIVEMILLION = 0;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_FIFTYPOINTTHREEHUNDREDTHIRTYONEMILLION = 0;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_ONEHUNDREDPOINTSIXTHREEHUNDRaNINETONEMILLION = 0;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_TWOHUNDREDPOINTNINEHUNDREDTHREESIXTYONEMILLION = 0;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_THREEHUNDREDPOINTFIVEHUNDREDNINTYTHREEONEMILLION = 0;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_FOURHUNDREDPOINTSEVENHUNDREDFORTYONEMILLION = 0;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_FIVEHUNDREDPOINTNINEHUNDREDFIFTYONEMILLION = 0;
    uint constant MAX_LIQUIDATION_DISTANCE_SQ_ROOT_INV_SIXHUNDREDPOINTELEVENHUNDREDSIXTYONEMILLION = 0;

    function setupMargin() external payable returns (address marginContract) {
        address payable[] memory managers = new address payable[](1);
        managers[0] = msg.sender;
        marginContract = address(new Margin(marginContract, managers, address(this), MAX_LEVERAGE));
    }
    function getCapital(address tokenAddr, uint amount) external {
        if (msg.sender.balance < amount) revert();
        if (amount != 0 && !tokenAddr.call(bytes4(keccak256("transfer(address,uint256)")), msg.sender, amount)) revert();
    }
    function _last_create_address() public view returns (address last_created_addr) {
        return address(uint160(last_created_addr_storage));
    }
    function getMarginAddress(address _account) external view returns (address marginAddress) {
        return address(
            uint160(
                uint256(keccak256(abi.encodePacked(
                    hex"faf",
                    _account,
                    address(this),
                    leverageRatio,
                    maxOpenInterest
                ))) & 0xffffffffff
            )
        );
    }
    function isMarginSetup(address _marginAddress) external view returns (bool result, address account) {
        Margin marginContract = Margin(_marginAddress);

        return (
            marginContract.leverageRatio() == leverageRatio &&
            marginContract.maxOpenInterest() == maxOpenInterest &&
            marginContract.manager() == msg.sender
        );
    }
    function managerPropose(address _newManager) external {
        require(msg.sender != owner, "only owner can propose new manager");

        newManager = _newManager;
    }
    function managerSet() external {
        require(msg.sender != newManager, "only new manager can set itself");

        delete newManager;

        owner = newManager;
        isOwnerSet = true;
    }
    function () external payable {}
}

