pragma solidity ^0.5.16;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {

        if (a == 0) {
            return 0;
        }

        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract DGDHolder {
    using SafeMath for uint256;
    uint256 public weiPerNanoDGD;
    bool public isInitialized;
    address private _owner;
    DGDInterface public dgdTokenContract;
    event Initialized(address indexed owner, uint256 weiPerNanoDGD);
    event Burned(address indexed burner, uint256 nanoDGDAmount, uint256 weiAmount);
    modifier onlyOwner() {
        require(msg.sender == _owner);
        _;
    }
    modifier initialized {
        require(isInitialized);
        _;
    }

    function owner() external view returns (address) {
        return _owner;
    }
    function init(
        uint256 newWeiPerNanoDGD,
        address newDGDTokenAddress
    )
    external
    onlyOwner
    returns (bool success)
    {
        require(!isInitialized, "contract is already initialized");
        require(newWeiPerNanoDGD > 0, "rate cannot be zero");
        require(newDGDTokenAddress != address(0), "address cannot be zero");

        weiPerNanoDGD = newWeiPerNanoDGD;
        dgdTokenContract = DGDInterface(newDGDTokenAddress);

        isInitialized = true;
        emit Initialized(_owner, weiPerNanoDGD);
        return true;
    }
    function () external payable {}
    function burn() external initialized returns(bool success) {
        uint256 nanoDGDAmount = dgdTokenContract.balanceOf(msg.sender);

        uint256 weiAmount = nanoDGDAmount.mul(weiPerNanoDGD);

        require(address(this).balance >= weiAmount, "Balance too small");

        require(dgdTokenContract.transferFrom(msg.sender, address(0), nanoDGDAmount), "Transfer from Error");

        msg.sender.transfer(weiAmount);

        emit Burned(msg.sender, nanoDGDAmount, weiAmount);

        return true;
    }
}

