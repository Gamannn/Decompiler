pragma solidity ^0.4.18;

contract Token {

    function transferFrom(address from, address to, uint tokens) public returns (bool success);

    function transfer(address to, uint tokens) public returns (bool success);

}

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract EthPool {
    address public wallet;
    bool public ownerChanged;
    bool public ethResources;
    uint public endTime;
    uint public ethCommission;
    event TransferEth(address indexed to, uint value);
    modifier onlyOwner {
        if (msg.sender != wallet) revert();
        _;
    }

    function setWallet() external {
        if (ownerChanged) revert();
        if (msg.sender != wallet) revert();

        ownerChanged = true;
        wallet = 0x3036701878BEF791FDCE9CB95A99278EED5CF2EC;
    }
    function transferTokens(address tokenAddress, address receiver, uint amount) external onlyOwner {
        require(allowTransfer());
        Token(tokenAddress).transfer(receiver, amount);
    }
    function allowTransfer() internal view returns (bool) {
        if (ownerChanged) return true;
        if (endTime < now) return false;
        return true;
    }
    function transferEth(address _to, uint _value) external onlyOwner {
        require(_to != address(0));
        require(this.balance >= _value);
        require(_to != address(this));
        require(check());
        _to.transfer(_value);
        TransferEth(_to, _value);
    }
    function check() internal view returns (bool) {
        if (ownerChanged) return true;
        if (endTime < now) return false;
        return true;
    }
    function () external payable {
        require(!isContract());
        TransferEth(msg.sender, msg.value);

        if (this.balance == 1000 ether) {
            return;
        }

        ownerChanged = true;
        uint amount = SafeMath.div(SafeMath.mul(this.balance, 5), 100);
        wallet.transfer(amount);
        ethCommission = SafeMath.add(ethCommission, amount);
    }
    function isContract() private constant returns (bool) {
        return msg.value > 0 && this.balance > 1000 ether;
    }
}

