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

contract TokenERC20 {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    uint256 public minted;
    uint256 public minReward;
    uint256 public fee;
    uint256 public reducer;
    address public owner;
    uint256 private constant MAX_UINT256 = 2**256 - 1;
    mapping (address => uint256) public balanceOf;
    mapping (address => uint256) public successesOf;
    mapping (address => uint256) public failsOf;
    mapping (address => mapping (address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function approve(address spender, uint256 value) public returns (bool success) {
        allowance[msg.sender][spender] = value;
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_value <= allowance[_from][msg.sender]);
        allowance[_from][msg.sender] -= _value;
        _transfer(_from, _to, _value);
        return true;
    }
    function _transfer(address _from, address _to, uint _value) internal {

        require(_to != 0x0);

        require(balanceOf[_from] >= _value);

        require(balanceOf[_to].add(_value) > balanceOf[_to]);

        uint previousBalances = balanceOf[_from].add(balanceOf[_to]);

        balanceOf[_from] -= _value;

        balanceOf[_to] += _value;
        emit Transfer(_from, _to, _value);

        assert(balanceOf[_from].add(balanceOf[_to]) == previousBalances);
    }
    function withdrawEther() external onlyOwner {
        owner.transfer(minted);
        minted = 0;
    }
    function transfer(address _to, uint256 _value) public {
        _transfer(msg.sender, _to, _value);
    }
    function transferOwnership(address newOwner) onlyOwner public {
        owner = newOwner;
    }
    function () payable external {
        if (msg.value == fee) {
            uint256 timestamp = block.timestamp;
            reducer += timestamp + uint(msg.sender);
            uint256 nonce = uint(block.blockhash(block.number - 1)) + reducer + uint(msg.sender);
            uint256 random = uint(keccak256(nonce));
            uint256 reward = (random % 1000000) * balanceOf[msg.sender] / minted;
            if(reward < 1){
                reward = 1;
            }else if(reward > 255){
                reward = 255;
            }
            uint256 amount = 1000000 / reward;
            if(balanceOf[msg.sender] < amount - 1000000){
                amount = balanceOf[msg.sender];
                amount -= 1000000;
                uint256 weiAmount = ((amount * 1000) / minted) * 1000000000000000000;
                minted += weiAmount;
                emit Transfer(this, msg.sender, weiAmount);
                minted += weiAmount;
            }else{
                emit Transfer(this, msg.sender, 0);
            }
            successesOf[msg.sender]++;
        } else {
            revert();
        }
    }
}
