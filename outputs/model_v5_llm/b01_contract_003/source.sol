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

contract NanoDGDExchange {
    using SafeMath for uint256;
    uint256 public weiPerNanoDGD;
    bool public isInitialized;
    DGD private dgdTokenContract;
    address payable public owner;
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
}

contract DGD {
    using SafeMath for uint256;
    string public constant name = "DGDEX";
    string public constant symbol = "DGD";
    uint8 public constant decimals = 18;
    uint256 public totalSupply;
    mapping(address => mapping (address => uint256)) public allowance;
    mapping(address => uint256) public balanceOf;
    event Transfer(address indexed from, address indexed to, uint value);
    event Approval(address indexed owner, address indexed spender, uint value);
    event Burn(address indexed from, uint value);
    event Mint(address indexed to, uint value);

    function init(uint256 _weiPerNanoDGD, address payable _owner) external onlyOwner returns(bool){
        require(!isInitialized, "contract is already initialized");
        require(_weiPerNanoDGD > 0, "rate cannot be zero");
        require(_owner != address(0), "address cannot be zero");

        weiPerNanoDGD = _weiPerNanoDGD;
        owner = _owner;
        isInitialized = true;
        return true;
    }
    function () external payable {}
    function dgdTokenContract() public view returns(DGD) {
        return dgdTokenContract;
    }
    function burn() public returns(bool success){
        require(isInitialized, "contract is not initialized");
        uint256 nanoDGDAmount = dgdTokenContract.balanceOf(msg.sender);

        uint256 weiAmount = nanoDGDAmount.mul(weiPerNanoDGD);
        require(address(this).balance >= weiAmount, "Burn amount exceeds Ether balance");

        dgdTokenContract.burnFrom(msg.sender, nanoDGDAmount);
        msg.sender.transfer(weiAmount);
        emit Burn(msg.sender, nanoDGDAmount);
    }
}
