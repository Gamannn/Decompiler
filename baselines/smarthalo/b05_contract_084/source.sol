pragma solidity >=0.8.0;

contract OptimizedContract {
uint256 public totalBalance;

address public ownerAddress;

mapping(address => uint256) public userBalances;

event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);

event TokenBurned(address indexed burner, uint256 amount);

event TokenMinted(address indexed minter, uint256 amount);

event EtherWithdrawn(address indexed withdrawer, uint256 amount);

function transferOwnership(address newOwner) public {
        require(msg.sender == ownerAddress, "Ownable: caller is not the owner");
        emit OwnershipTransferred(ownerAddress, newOwner);
        ownerAddress = newOwner;
    }

function burnTokens(uint256 amount) public {
        require(msg.sender != address(0), "ERC20: burn from the zero address");
        require(amount <= userBalances[msg.sender], "ERC20: burn amount exceeds balance");

        userBalances[msg.sender] -= amount;
        totalBalance -= amount;

        emit TokenBurned(msg.sender, amount);
    }

function mintTokens(uint256 amount) public {
        require(msg.sender != address(0), "ERC20: mint to the zero address");
        userBalances[msg.sender] += amount;
        totalBalance += amount;

        emit TokenMinted(msg.sender, amount);
    }

function withdrawEther(uint256 amount) public {
        require(msg.sender != address(0), "ERC20: withdraw from the zero address");
        require(address(this).balance >= amount, "ERC20: insufficient balance");

        payable(msg.sender).transfer(amount);
        emit EtherWithdrawn(msg.sender, amount);
    }

function getOwner() public view returns (address) {
        return ownerAddress;
    }

function getUserBalance(address user) public view returns (uint256) {
        return userBalances[user];
    }
}
