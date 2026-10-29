pragma solidity ^0.4.24;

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

interface IERC223Receiver {
    function tokenFallback(address _from, uint256 _value, bytes _data) external;
}

interface ERC20Interface {
    function transfer(address to, uint256 tokens) external returns (bool success);
}

contract STT {
    using SafeMath for uint256;
    address public owner;
    string constant public name = "STT";
    string constant public symbol = "STT";
    uint8 constant public decimals = 18;
    uint256 constant public totalSupply = 100000000000000000000000000;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function approve(address spender, uint256 value) public returns (bool success) {
        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_value <= allowance[_from][msg.sender]);
        allowance[_from][msg.sender] -= _value;
        _transfer(_from, _to, _value);
        return true;
    }
    function _transfer(address _from, address _to, uint256 _value) internal {
        require(_to != address(0));
        require(balanceOf[_from] >= _value);
        require(balanceOf[_to].add(_value) > balanceOf[_to]);

        balanceOf[_from] -= _value;
        balanceOf[_to] += _value;
        emit Transfer(_from, _to, _value);

        if(isContract(_to)) {
            IERC223Receiver receiver = IERC223Receiver(_to);
            receiver.tokenFallback(_from, _value, "");
        }
    }
    function isContract(address _addr) internal view returns (bool is_contract) {
        uint length;
        assembly {

            length := extcodesize(_addr)
        }
        return (length>0);
    }
    function withdraw() external onlyOwner {
        owner.transfer(address(this).balance);
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        _transfer(msg.sender, _to, _value);
        return true;
    }
    function transfer(address _to, uint256 _value, bytes _data) public returns (bool success) {
        require(_to != address(0));
        require(balanceOf[msg.sender] >= _value);

        bool isContract = (_to.balance > 0);
        balanceOf[msg.sender] -= _value;
        balanceOf[_to] += _value;

        if(isContract){
            IERC223Receiver receiver = IERC223Receiver(_to);
            receiver.tokenFallback(msg.sender, _value, _data);
        }

        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function tokenFallback(address from, uint256 value, bytes data) external {}
    function transferOwnership(address newOwner) external onlyOwner {
        owner = newOwner;
    }
    function transferToken(address tokenAddress, address to, uint256 tokens) public onlyOwner {
        ERC20Interface(tokenAddress).transfer(to, tokens);
    }
    function () external payable {}
}