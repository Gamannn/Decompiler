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

contract Decompiled {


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


// dropped 1 malformed fragment(s) from the model output
